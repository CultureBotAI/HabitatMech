# Dry bulk density in wheel tracks and undisturbed sandy forest soil at Putte

- Review: 20261216T023824Z-putte-sandy-forest-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:35:52.843305Z
- Finished UTC: 2026-12-16T02:38:24.345889Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 0–10 cm, mean dry bulk density was 1,499 ± 102.3 kg/m³ inside the tracks and 1,309 ± 249.9 kg/m³ in the undisturbed reference. At 10–20 cm, mean dry bulk density was 1,520 ± 124.9 kg/m³ inside the tracks and 1,422 ± 118.1 kg/m³ in the undisturbed reference.

## Scope And Provenance

Site 1 in Putte, the Netherlands, was a 75-year-old Scots pine plantation on sand to loamy sand. The stand occupied former heathland where ploughing had broken the podzol profile. During the first mechanized thinning of this stand in 2004, selected locations received one harvester pass and one loaded-forwarder pass. Each pass included a return trip. The authors compared mineral soil within those wheel tracks with nearby soil left undisturbed during thinning.

Selection: The native sandy forest soil record has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Forest soil (4224), with two ORGANISM assertions, and forest soil (ENVO:00002261) as its parent. The Putte forest is an independently documented field example. The source does not establish that either frozen GOLD organism came from Putte.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.81558d23af | data/habitats/terrestrial/forest_soil__f4b7712d.yaml | generated | sandy forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |

## Scientific And Domain Assessments

### Field comparison of dry bulk density after mechanized thinning

evidence: supported. Targets: habitatmech:GOLD.81558d23af.

Dry bulk density was measured in intact ring cores from the surface downward. At each depth, seven undisturbed pits supplied four cores each and five tracked pits supplied eight each. Table 2 reports core means and standard deviations. Table 2 assigns different Tukey groups within each depth at α = 0.05. The printed P &lt; 0.001 values summarize the separate omnibus tests across all positions and traffic levels.

## Findings

### F1: Sandy forest soil lacks a directly measured field comparison of soil bulk density

minor / open / confirmed; issue key: putte-sandy-forest-soil.

The existing Eichorst and Kuske graph concerns cellulose-amended microcosms prepared from pooled North Carolina Baymeade forest sand. The applied forest-texture review verified its four edges. The Putte measurements add a separate study of soil in place.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Putte Site 1 comparison of mineral-soil dry bulk density in wheel tracks and undisturbed ground at two depths.

- Verify habitat identity, treatment positions, nested sampling, depth-specific means and standard deviations against the original study.
- Preserve the original graph, history, source attestation and mapping. Compare 3,218 native concepts and paths, inspect the forced canary and validate the overlay, record and new history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__f4b7712d.yaml; Definition, parent and GOLD path 4224 | supports | The native sandy forest soil record has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Forest soil (4224), with two ORGANISM assertions, and forest soil (ENVO:00002261) as its parent. The Putte forest is an independently documented field example. The source does not establish that either frozen GOLD organism came from Putte. |
| E2 | reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml; Sandy forest soil and the Baymeade cellulose graph | supports | The existing Eichorst and Kuske graph concerns cellulose-amended microcosms prepared from pooled North Carolina Baymeade forest sand. The applied forest-texture review verified its four edges. The Putte measurements add a separate study of soil in place. |
| E3 | https://doi.org/10.1016/j.foreco.2007.01.019; Original journal Methods §§2.1–2.3 and Tables 1–2, Site 1. Snapshot is the local transcription of the four journal cells. | supports | During the first mechanized thinning of this stand in 2004, selected locations received one harvester pass and one loaded-forwarder pass. Each pass included a return trip. The authors compared mineral soil within those wheel tracks with nearby soil left undisturbed during thinning. At 0–10 cm, mean dry bulk density was 1,499 ± 102.3 kg/m³ inside the tracks and 1,309 ± 249.9 kg/m³ in the undisturbed reference. At 10–20 cm, mean dry bulk density was 1,520 ± 124.9 kg/m³ inside the tracks and 1,422 ± 118.1 kg/m³ in the undisturbed reference. |
| E4 | https://www.ugent.be/plone_portal/bw/environment/en/research/fornalab/publications/phd-ampoorter-evy; First author’s dissertation, chapter 3, pp. 49–55, Tables 3.1 and 3.2. The printed SD is rounded here. | supports | Site 1 in Putte, the Netherlands, was a 75-year-old Scots pine plantation on sand to loamy sand. The stand occupied former heathland where ploughing had broken the podzol profile. Dry bulk density was measured in intact ring cores from the surface downward. At each depth, seven undisturbed pits supplied four cores each and five tracked pits supplied eight each. Table 2 reports core means and standard deviations. Table 2 assigns different Tukey groups within each depth at α = 0.05. The printed P &lt; 0.001 values summarize the separate omnibus tests across all positions and traffic levels. |

## Limits And Additional Notes

- The two depths were sampled in the same pits. Traffic locations were selected and the reference was shared among treatments. The measurements come from one stand and compare sampled positions after traffic. They do not separate the contributions of the two machines or measure a pre-to-post change at the same point.
- The native sandy forest soil record has GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Forest soil (4224), with two ORGANISM assertions, and forest soil (ENVO:00002261) as its parent. The Putte forest is an independently documented field example. The source does not establish that either frozen GOLD organism came from Putte.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T023824Z-putte-sandy-forest-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Dry bulk density in wheel tracks and undisturbed sandy forest soil at Putte
started_at: '2026-12-16T02:35:52.843305Z'
finished_at: '2026-12-16T02:38:24.345889Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the journal article and checked its two Site
    1 rows against Chapter 3 of the first author’s institutional dissertation. An
    independent reader verified the original journal values, units, letters and nested
    sampling.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 0–10 cm, mean dry bulk density was 1,499 ± 102.3 kg/m³ inside the tracks
  and 1,309 ± 249.9 kg/m³ in the undisturbed reference. At 10–20 cm, mean dry bulk
  density was 1,520 ± 124.9 kg/m³ inside the tracks and 1,422 ± 118.1 kg/m³ in the
  undisturbed reference.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
    sha256: 0cc84018a3304fa4a2ae5f6dd34ba7d871157f3863e63affde54a338e50ef965
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T160128Z-forest-texture-causal-enrichment-assessment/review.yaml
    sha256: c568295aff0746aebc5d9325a206a79bc49ce8baaed760fa76814c32768d6c3e
    role: context
  - path: reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml
    sha256: 0c59ee95ada3ddeffa6baaf32677dde0bf8c5b131d998c9a229469f1d5e976dd
    role: context
targets:
- target_id: habitatmech:GOLD.81558d23af
  label: sandy forest soil
  path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
scope:
  description: Site 1 in Putte, the Netherlands, was a 75-year-old Scots pine plantation
    on sand to loamy sand. The stand occupied former heathland where ploughing had
    broken the podzol profile. During the first mechanized thinning of this stand
    in 2004, selected locations received one harvester pass and one loaded-forwarder
    pass. Each pass included a return trip. The authors compared mineral soil within
    those wheel tracks with nearby soil left undisturbed during thinning.
  selection: The native sandy forest soil record has GOLD path Environmental > Terrestrial
    > Soil > Sand > Forest soil (4224), with two ORGANISM assertions, and forest soil
    (ENVO:00002261) as its parent. The Putte forest is an independently documented
    field example. The source does not establish that either frozen GOLD organism
    came from Putte.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.81558d23af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  locator: Definition, parent and GOLD path 4224
  summary: The native sandy forest soil record has GOLD path Environmental > Terrestrial
    > Soil > Sand > Forest soil (4224), with two ORGANISM assertions, and forest soil
    (ENVO:00002261) as its parent. The Putte forest is an independently documented
    field example. The source does not establish that either frozen GOLD organism
    came from Putte.
  snapshot_sha256: 0cc84018a3304fa4a2ae5f6dd34ba7d871157f3863e63affde54a338e50ef965
  accessed_at: '2026-12-16T02:38:24.345889Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml
  locator: Sandy forest soil and the Baymeade cellulose graph
  summary: The existing Eichorst and Kuske graph concerns cellulose-amended microcosms
    prepared from pooled North Carolina Baymeade forest sand. The applied forest-texture
    review verified its four edges. The Putte measurements add a separate study of
    soil in place.
  snapshot_sha256: 0c59ee95ada3ddeffa6baaf32677dde0bf8c5b131d998c9a229469f1d5e976dd
  accessed_at: '2026-12-16T02:38:24.345889Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2007.01.019
  locator: Original journal Methods §§2.1–2.3 and Tables 1–2, Site 1. Snapshot is
    the local transcription of the four journal cells.
  summary: During the first mechanized thinning of this stand in 2004, selected locations
    received one harvester pass and one loaded-forwarder pass. Each pass included
    a return trip. The authors compared mineral soil within those wheel tracks with
    nearby soil left undisturbed during thinning. At 0–10 cm, mean dry bulk density
    was 1,499 ± 102.3 kg/m³ inside the tracks and 1,309 ± 249.9 kg/m³ in the undisturbed
    reference. At 10–20 cm, mean dry bulk density was 1,520 ± 124.9 kg/m³ inside the
    tracks and 1,422 ± 118.1 kg/m³ in the undisturbed reference.
  snapshot_sha256: 8f1c4467c3d4d9c130d4ae5f0ab0449353752c53f2365b53e24670bcf90c82e4
  accessed_at: '2026-12-16T02:38:24.345889Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.ugent.be/plone_portal/bw/environment/en/research/fornalab/publications/phd-ampoorter-evy
  locator: First author’s dissertation, chapter 3, pp. 49–55, Tables 3.1 and 3.2.
    The printed SD is rounded here.
  summary: Site 1 in Putte, the Netherlands, was a 75-year-old Scots pine plantation
    on sand to loamy sand. The stand occupied former heathland where ploughing had
    broken the podzol profile. Dry bulk density was measured in intact ring cores
    from the surface downward. At each depth, seven undisturbed pits supplied four
    cores each and five tracked pits supplied eight each. Table 2 reports core means
    and standard deviations. Table 2 assigns different Tukey groups within each depth
    at α = 0.05. The printed P < 0.001 values summarize the separate omnibus tests
    across all positions and traffic levels.
  snapshot_sha256: 3751d8991e19cda9f480c3299e4820b65400bd778fb1b8a5182f8641f6e06e8d
  accessed_at: '2026-12-16T02:38:24.345889Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/putte-sandy-forest-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/putte-sandy-forest-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/putte-sandy-forest-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field comparison of dry bulk density after mechanized thinning
  outcome: supported
  summary: Dry bulk density was measured in intact ring cores from the surface downward.
    At each depth, seven undisturbed pits supplied four cores each and five tracked
    pits supplied eight each. Table 2 reports core means and standard deviations.
    Table 2 assigns different Tukey groups within each depth at α = 0.05. The printed
    P < 0.001 values summarize the separate omnibus tests across all positions and
    traffic levels.
  target_ids:
  - habitatmech:GOLD.81558d23af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: putte-sandy-forest-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Sandy forest soil lacks a directly measured field comparison of soil bulk
    density
  description: The existing Eichorst and Kuske graph concerns cellulose-amended microcosms
    prepared from pooled North Carolina Baymeade forest sand. The applied forest-texture
    review verified its four edges. The Putte measurements add a separate study of
    soil in place.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Putte Site 1 comparison of mineral-soil dry bulk density in
    wheel tracks and undisturbed ground at two depths.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify habitat identity, treatment positions, nested sampling, depth-specific
    means and standard deviations against the original study.
  - Preserve the original graph, history, source attestation and mapping. Compare
    3,218 native concepts and paths, inspect the forced canary and validate the overlay,
    record and new history.
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
limitations:
- The two depths were sampled in the same pits. Traffic locations were selected and
  the reference was shared among treatments. The measurements come from one stand
  and compare sampled positions after traffic. They do not separate the contributions
  of the two machines or measure a pre-to-post change at the same point.
- The native sandy forest soil record has GOLD path Environmental > Terrestrial >
  Soil > Sand > Forest soil (4224), with two ORGANISM assertions, and forest soil
  (ENVO:00002261) as its parent. The Putte forest is an independently documented field
  example. The source does not establish that either frozen GOLD organism came from
  Putte.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T122725Z-forest-texture-current-applied-followup
  relationship: The existing Eichorst and Kuske graph concerns cellulose-amended microcosms
    prepared from pooled North Carolina Baymeade forest sand. The applied forest-texture
    review verified its four edges. The Putte measurements add a separate study of
    soil in place.
```
