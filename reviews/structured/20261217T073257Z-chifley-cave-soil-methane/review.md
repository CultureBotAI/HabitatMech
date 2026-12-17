# Methane depletion by whole soil from Chifley Cave

- Review: 20261217T073257Z-chifley-cave-soil-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:31:13.969156Z
- Finished UTC: 2026-12-17T07:32:57.011651Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In laboratory incubations, untreated soil from Chifley Cave depleted the headspace methane within 20 days. The sterilized soil controls showed no depletion. Initial rates ranged from 0.81 to 3.93 nmol CH₄ per gram of soil per hour across five locations within the cave.

## Scope And Provenance

Untreated and heat-sterilized whole soil from Chifley Cave; gas depletion in laboratory incubations and the initial methane depletion rates of five soil samples with named origins.

Selection: The native leaf names soil within a cave. The article Methods and Supplementary Table 3 explicitly identify soil from inside Chifley Cave. The field occurrence is independent of the frozen GOLD organism assertion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ba3ee90b1409ea03d34720408d2c18f550463050.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5aba47d0e6 | data/habitats/terrestrial/soil__adaa5f28.yaml | generated | cave soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |

## Scientific And Domain Assessments

### Methane loss in laboratory incubations of whole soil from Chifley Cave

evidence: supported. Targets: habitatmech:GOLD.5aba47d0e6.

The authors tested whole soil samples from inside Chifley Cave, New South Wales. They compared methane loss from the enclosed air in untreated soil incubations with heat-sterilized soil controls. The paper also calls the recovered material cave sediment; Supplementary Table 3 identifies the tested material as cave soil. The live-soil incubations depleted the initial 1,000 ppm methane within 20 days. The authors observed no methane depletion in the sterilized soil controls. This is a laboratory headspace concentration change and the paper reports no site-specific control rates. Supplementary Table 3 identifies soils from Upper and Lower Katie’s Bower, Flitch of Bacon, the pool behind the door and the niche outside the internal door. The five locations were within the same cave. The researchers compared their initial depletion rates under common laboratory conditions. The initial rates were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of soil per hour at Upper and Lower Katie’s Bower. The other three soils gave 3.06 ± 0.46 at Flitch of Bacon, 3.93 ± 0.23 at the pool behind the door and 0.81 ± 0.07 at the niche outside the internal door. The source reports no test of differences among these locations.

## Findings

### F1: A controlled carbon response of whole cave soil is documented for Chifley Cave

minor / open / confirmed; issue key: chifley-cave-soil-methane.

The authors tested whole soil samples from inside Chifley Cave, New South Wales. They compared methane loss from the enclosed air in untreated soil incubations with heat-sterilized soil controls. The paper also calls the recovered material cave sediment; Supplementary Table 3 identifies the tested material as cave soil. The live-soil incubations depleted the initial 1,000 ppm methane within 20 days. The authors observed no methane depletion in the sterilized soil controls. This is a laboratory headspace concentration change and the paper reports no site-specific control rates. Supplementary Table 3 identifies soils from Upper and Lower Katie’s Bower, Flitch of Bacon, the pool behind the door and the niche outside the internal door. The five locations were within the same cave. The researchers compared their initial depletion rates under common laboratory conditions. The initial rates were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of soil per hour at Upper and Lower Katie’s Bower. The other three soils gave 3.06 ± 0.46 at Flitch of Bacon, 3.93 ± 0.23 at the pool behind the door and 0.81 ± 0.07 at the niche outside the internal door. The source reports no test of differences among these locations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the whole-soil incubation and site-specific initial methane depletion rates from Chifley Cave.

- Preserve all three earlier graphs and their events and the single GOLD occurrence.
- Read all five rate estimates from the original Supplementary Table 3 and check the sterilized comparison in the main paper.
- Validate the forced canary and obtain a strict evidence report on the final input.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__adaa5f28.yaml; Native identity and source attestation | supports | The native leaf names soil within a cave. The article Methods and Supplementary Table 3 explicitly identify soil from inside Chifley Cave. The field occurrence is independent of the frozen GOLD organism assertion. |
| E2 | https://doi.org/10.1038/s41598-017-07769-6; Methods, Methanotrophic consumption of methane in cave sediments; Supplementary Table 3 for material confirmation | supports | The authors tested whole soil samples from inside Chifley Cave, New South Wales. They compared methane loss from the enclosed air in untreated soil incubations with heat-sterilized soil controls. The paper also calls the recovered material cave sediment; Supplementary Table 3 identifies the tested material as cave soil. |
| E3 | https://doi.org/10.1038/s41598-017-07769-6; Results, Methanotrophic bacteria, laboratory microcosms; Methods, soil samples and sterilized controls | supports | The live-soil incubations depleted the initial 1,000 ppm methane within 20 days. The authors observed no methane depletion in the sterilized soil controls. This is a laboratory headspace concentration change and the paper reports no site-specific control rates. |
| E4 | https://doi.org/10.1038/s41598-017-07769-6; Supplementary Table 3, five source locations, and main laboratory Methods | supports | Supplementary Table 3 identifies soils from Upper and Lower Katie’s Bower, Flitch of Bacon, the pool behind the door and the niche outside the internal door. The five locations were within the same cave. The researchers compared their initial depletion rates under common laboratory conditions. |
| E5 | https://doi.org/10.1038/s41598-017-07769-6; Supplementary Table 3, initial rates in cave soil | supports | The initial rates were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of soil per hour at Upper and Lower Katie’s Bower. The other three soils gave 3.06 ± 0.46 at Flitch of Bacon, 3.93 ± 0.23 at the pool behind the door and 0.81 ± 0.07 at the niche outside the internal door. The source reports no test of differences among these locations. |

## Limits And Additional Notes

- Supplementary Table 3 uses grams of soil without specifying a dry or wet mass basis. The assays used soils adjusted to 10% moisture by weight. The table gives a dispersion beside each rate without identifying that statistic or a replicate count for the gas-rate assay.
- The controlled soil-vial result and five site-specific rates describe laboratory headspace methane depletion. They establish neither a field uptake rate nor the organisms responsible. The overlying karst soil, the separately measured mixed rock–sediment surface, and seasonal cave-air observations are distinct sources of evidence.
- The five positions represent different sampling locations within one cave. Initial-rate differences have no assigned field driver or site-level significance test. The authors give the sterilized comparison for the assay collectively.
- The new study supplies an independent cave-soil example. It does not link the single organism assertion in the two frozen GOLD nodes to any specimen or treatment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T073257Z-chifley-cave-soil-methane
kind: record
repository: CultureBotAI/HabitatMech
title: Methane depletion by whole soil from Chifley Cave
started_at: '2026-12-17T07:31:13.969156Z'
finished_at: '2026-12-17T07:32:57.011651Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the authors’ original article and plotted table image,
    verified the archived supplemental PDF bytes against publisher metadata and independently
    cross-checked all five measured rates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In laboratory incubations, untreated soil from Chifley Cave depleted the
  headspace methane within 20 days. The sterilized soil controls showed no depletion.
  Initial rates ranged from 0.81 to 3.93 nmol CH₄ per gram of soil per hour across
  five locations within the cave.
source:
  git_revision: ba3ee90b1409ea03d34720408d2c18f550463050
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil__adaa5f28.yaml
    sha256: 6264da819ed3e2ed476350c9c131b61307c9f3ca9d6040c27e8d1e1e9b3d3615
    role: target
  - path: reviews/structured/20261217T065700Z-pindal-cave-soil-gas-exchange/review.yaml
    sha256: 24e6d3c2d0471eeb69e9f5d1c0b35aac73895ad476ffebd80add7e3404805461
    role: context
targets:
- target_id: habitatmech:GOLD.5aba47d0e6
  label: cave soil
  path: data/habitats/terrestrial/soil__adaa5f28.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
scope:
  description: Untreated and heat-sterilized whole soil from Chifley Cave; gas depletion
    in laboratory incubations and the initial methane depletion rates of five soil
    samples with named origins.
  selection: The native leaf names soil within a cave. The article Methods and Supplementary
    Table 3 explicitly identify soil from inside Chifley Cave. The field occurrence
    is independent of the frozen GOLD organism assertion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5aba47d0e6
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__adaa5f28.yaml
  locator: Native identity and source attestation
  summary: The native leaf names soil within a cave. The article Methods and Supplementary
    Table 3 explicitly identify soil from inside Chifley Cave. The field occurrence
    is independent of the frozen GOLD organism assertion.
  snapshot_sha256: 6264da819ed3e2ed476350c9c131b61307c9f3ca9d6040c27e8d1e1e9b3d3615
  accessed_at: '2026-12-17T07:32:57.011651Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-07769-6
  locator: Methods, Methanotrophic consumption of methane in cave sediments; Supplementary
    Table 3 for material confirmation
  summary: The authors tested whole soil samples from inside Chifley Cave, New South
    Wales. They compared methane loss from the enclosed air in untreated soil incubations
    with heat-sterilized soil controls. The paper also calls the recovered material
    cave sediment; Supplementary Table 3 identifies the tested material as cave soil.
  snapshot_sha256: 3f878ba00c70c57352424d32a6b7c023eb42944f5dd1482add8f789a4ca7ea67
  accessed_at: '2026-12-17T07:32:57.011651Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-07769-6
  locator: Results, Methanotrophic bacteria, laboratory microcosms; Methods, soil
    samples and sterilized controls
  summary: The live-soil incubations depleted the initial 1,000 ppm methane within
    20 days. The authors observed no methane depletion in the sterilized soil controls.
    This is a laboratory headspace concentration change and the paper reports no site-specific
    control rates.
  snapshot_sha256: 3f878ba00c70c57352424d32a6b7c023eb42944f5dd1482add8f789a4ca7ea67
  accessed_at: '2026-12-17T07:32:57.011651Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-07769-6
  locator: Supplementary Table 3, five source locations, and main laboratory Methods
  summary: Supplementary Table 3 identifies soils from Upper and Lower Katie’s Bower,
    Flitch of Bacon, the pool behind the door and the niche outside the internal door.
    The five locations were within the same cave. The researchers compared their initial
    depletion rates under common laboratory conditions.
  snapshot_sha256: 4f4fc7b60a87d645617adde3958073fdbc6871a91564aa55831d4ffa0d0ea7d8
  accessed_at: '2026-12-17T07:32:57.011651Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-07769-6
  locator: Supplementary Table 3, initial rates in cave soil
  summary: The initial rates were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of
    soil per hour at Upper and Lower Katie’s Bower. The other three soils gave 3.06
    ± 0.46 at Flitch of Bacon, 3.93 ± 0.23 at the pool behind the door and 0.81 ±
    0.07 at the niche outside the internal door. The source reports no test of differences
    among these locations.
  snapshot_sha256: 4f4fc7b60a87d645617adde3958073fdbc6871a91564aa55831d4ffa0d0ea7d8
  accessed_at: '2026-12-17T07:32:57.011651Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil__adaa5f28.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chifley-cave-soil-methane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chifley-cave-soil-methane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chifley-cave-soil-methane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane loss in laboratory incubations of whole soil from Chifley Cave
  outcome: supported
  summary: The authors tested whole soil samples from inside Chifley Cave, New South
    Wales. They compared methane loss from the enclosed air in untreated soil incubations
    with heat-sterilized soil controls. The paper also calls the recovered material
    cave sediment; Supplementary Table 3 identifies the tested material as cave soil.
    The live-soil incubations depleted the initial 1,000 ppm methane within 20 days.
    The authors observed no methane depletion in the sterilized soil controls. This
    is a laboratory headspace concentration change and the paper reports no site-specific
    control rates. Supplementary Table 3 identifies soils from Upper and Lower Katie’s
    Bower, Flitch of Bacon, the pool behind the door and the niche outside the internal
    door. The five locations were within the same cave. The researchers compared their
    initial depletion rates under common laboratory conditions. The initial rates
    were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of soil per hour at Upper and
    Lower Katie’s Bower. The other three soils gave 3.06 ± 0.46 at Flitch of Bacon,
    3.93 ± 0.23 at the pool behind the door and 0.81 ± 0.07 at the niche outside the
    internal door. The source reports no test of differences among these locations.
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: chifley-cave-soil-methane
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled carbon response of whole cave soil is documented for Chifley
    Cave
  description: The authors tested whole soil samples from inside Chifley Cave, New
    South Wales. They compared methane loss from the enclosed air in untreated soil
    incubations with heat-sterilized soil controls. The paper also calls the recovered
    material cave sediment; Supplementary Table 3 identifies the tested material as
    cave soil. The live-soil incubations depleted the initial 1,000 ppm methane within
    20 days. The authors observed no methane depletion in the sterilized soil controls.
    This is a laboratory headspace concentration change and the paper reports no site-specific
    control rates. Supplementary Table 3 identifies soils from Upper and Lower Katie’s
    Bower, Flitch of Bacon, the pool behind the door and the niche outside the internal
    door. The five locations were within the same cave. The researchers compared their
    initial depletion rates under common laboratory conditions. The initial rates
    were 1.06 ± 0.20 and 1.21 ± 0.27 nmol CH₄ per gram of soil per hour at Upper and
    Lower Katie’s Bower. The other three soils gave 3.06 ± 0.46 at Flitch of Bacon,
    3.93 ± 0.23 at the pool behind the door and 0.81 ± 0.07 at the niche outside the
    internal door. The source reports no test of differences among these locations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the whole-soil incubation and site-specific initial methane depletion
    rates from Chifley Cave.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three earlier graphs and their events and the single GOLD occurrence.
  - Read all five rate estimates from the original Supplementary Table 3 and check
    the sterilized comparison in the main paper.
  - Validate the forced canary and obtain a strict evidence report on the final input.
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
limitations:
- Supplementary Table 3 uses grams of soil without specifying a dry or wet mass basis.
  The assays used soils adjusted to 10% moisture by weight. The table gives a dispersion
  beside each rate without identifying that statistic or a replicate count for the
  gas-rate assay.
- The controlled soil-vial result and five site-specific rates describe laboratory
  headspace methane depletion. They establish neither a field uptake rate nor the
  organisms responsible. The overlying karst soil, the separately measured mixed rock–sediment
  surface, and seasonal cave-air observations are distinct sources of evidence.
- The five positions represent different sampling locations within one cave. Initial-rate
  differences have no assigned field driver or site-level significance test. The authors
  give the sterilized comparison for the assay collectively.
- The new study supplies an independent cave-soil example. It does not link the single
  organism assertion in the two frozen GOLD nodes to any specimen or treatment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T065700Z-pindal-cave-soil-gas-exchange
  relationship: The earlier studies tested a compound associated with a cave-soil
    isolate, measured soil composition at Bromélias and measured natural gas fluxes
    at Pindal. The Chifley study directly compares whole untreated and sterilized
    cave soil in a laboratory gas assay.
```
