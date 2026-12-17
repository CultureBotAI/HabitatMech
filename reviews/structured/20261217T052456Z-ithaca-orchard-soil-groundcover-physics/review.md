# Field soil temperature and core water retention under hay-straw mulch and tillage at an Ithaca apple orchard

- Review: 20261217T052456Z-ithaca-orchard-soil-groundcover-physics
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:23:37.553439Z
- Finished UTC: 2026-12-17T05:24:56.200848Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At an Ithaca apple orchard, annually mulched tree rows had cooler midday soil at 5 cm than monthly rototilled rows during summer 1989. In 1991 intact surface cores from mulched rows also retained more water at the same applied pressures.

## Scope And Provenance

Two physical properties of the tree-row soil in a single experimental apple orchard in Ithaca, New York.

Selection: Apple trees grew in the sampled Hudson silty-clay loam and orchard floor treatments were assigned to tree-row strips. The field material meets the native orchard soil definition independently of the GOLD attestations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 49a1d7e86dcecb75043332261a07285361d85f7d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005772 | The native validation passed. |
| overlay | passed | True | ENVO:00005772 | The native validation passed. |
| strict | passed | True | ENVO:00005772 | The native validation passed. |

## Scientific And Domain Assessments

### Orchard floor management and soil temperature and moisture release

evidence: supported. Targets: ENVO:00005772.

In a nonirrigated apple orchard at Ithaca, New York, Merwin et al. randomly assigned groundcover systems to tree-row strips in a blocked experiment split by cultivar. Six strips per treatment each contained eight trees. The hay-straw mulch was renewed annually, while the comparison strips were rototilled monthly during the growing season. In summer 1989 the hay-straw mulch strips had cooler soil at 5 cm than the rototilled strips. In their midsummer summary the authors group mulch with crownvetch at 16–20 °C and rototillage with bare herbicide treatments at 25–28 °C. Figure 4 reports six replicate readings per treatment and date, taken around midday at unshaded points. Overcast dates showed smaller treatment differences. After six seasons, intact cores taken in August 1991 from 1–9 cm in the mulched strips retained more water per unit soil volume than cores from the rototilled strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per cubic centimetre of soil and six observations per treatment at each pressure. The authors found no significant treatment difference in the 1989 moisture-release test.

## Findings

### F1: A separate Ithaca trial shows physical effects of groundcover on orchard soil

minor / open / confirmed; issue key: ithaca-orchard-soil-groundcover-physics.

In a nonirrigated apple orchard at Ithaca, New York, Merwin et al. randomly assigned groundcover systems to tree-row strips in a blocked experiment split by cultivar. Six strips per treatment each contained eight trees. The hay-straw mulch was renewed annually, while the comparison strips were rototilled monthly during the growing season. In summer 1989 the hay-straw mulch strips had cooler soil at 5 cm than the rototilled strips. In their midsummer summary the authors group mulch with crownvetch at 16–20 °C and rototillage with bare herbicide treatments at 25–28 °C. Figure 4 reports six replicate readings per treatment and date, taken around midday at unshaded points. Overcast dates showed smaller treatment differences. After six seasons, intact cores taken in August 1991 from 1–9 cm in the mulched strips retained more water per unit soil volume than cores from the rototilled strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per cubic centimetre of soil and six observations per treatment at each pressure. The authors found no significant treatment difference in the 1989 moisture-release test.

## Recommended Actions And Acceptance Checks

### ACT1

Add the replicated Ithaca comparison of field midday soil temperature and laboratory water retention of intact cores under hay-straw mulch and rototillage.

- Check native orchard soil identity, both GOLD source attestations and all three previous graphs.
- Verify the strip-level randomized experiment and distinguish the grouped midsummer temperature ranges from measurements on field cores at applied pressures.
- Regenerate one owner and validate the full native record, graph, history and evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard_soil.yaml; Native identity and source attestation | supports | Apple trees grew in the sampled Hudson silty-clay loam and orchard floor treatments were assigned to tree-row strips. The field material meets the native orchard soil definition independently of the GOLD attestations. |
| E2 | https://doi.org/10.21273/JASHS.119.2.216; pp. 216–217, experimental design and tree-row groundcover methods | supports | In a nonirrigated apple orchard at Ithaca, New York, Merwin et al. randomly assigned groundcover systems to tree-row strips in a blocked experiment split by cultivar. Six strips per treatment each contained eight trees. The hay-straw mulch was renewed annually, while the comparison strips were rototilled monthly during the growing season. |
| E3 | https://doi.org/10.21273/JASHS.119.2.216; Soil temperature Results and Fig. 4, 1989 midday field measurements | supports | In summer 1989 the hay-straw mulch strips had cooler soil at 5 cm than the rototilled strips. In their midsummer summary the authors group mulch with crownvetch at 16–20 °C and rototillage with bare herbicide treatments at 25–28 °C. Figure 4 reports six replicate readings per treatment and date, taken around midday at unshaded points. Overcast dates showed smaller treatment differences. |
| E4 | https://doi.org/10.21273/JASHS.119.2.216; Physical methods, Fig. 3 and soil-water-retention Results, intact topsoil cores | supports | After six seasons, intact cores taken in August 1991 from 1–9 cm in the mulched strips retained more water per unit soil volume than cores from the rototilled strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per cubic centimetre of soil and six observations per treatment at each pressure. The authors found no significant treatment difference in the 1989 moisture-release test. |

## Limits And Additional Notes

- The field experiment was conducted on Hudson silty-clay loam at one orchard. In April 1986 the investigators planted alternating apple cultivar rows after eight years of hay production. The six field strips per treatment were the units of assignment. The eight trees in a strip, observation dates and successive pressures on a core do not add independent field replicates.
- Figure 4 describes roughly weekly midday measurements during the 1989 growing season. Methods specify May–September and the Results describe May–October. The reported midsummer temperature ranges group several treatments by thermal response. They do not give separate exact mulch or tillage means, night temperatures, continuous maxima or year-to-year differences.
- Figure 3 concerns extracted surface cores at imposed pressures. Figure 4 concerns temperatures measured in place. No rainfall event, soil-water flux, evapotranspiration, or nitrate loss is quantified by either comparison. The authors give LSD bars for treatment means at each pressure or date without reporting a pooled pair-specific confidence interval.
- The experiment compares an annually mulched orchard floor and a repeatedly cultivated orchard floor. Cover, disturbance, and vegetation could all differ. Their individual contributions to temperature and water retention were not experimentally separated.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T052456Z-ithaca-orchard-soil-groundcover-physics
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil temperature and core water retention under hay-straw mulch and tillage
  at an Ithaca apple orchard
started_at: '2026-12-17T05:23:37.553439Z'
finished_at: '2026-12-17T05:24:56.200848Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Methods, Figures 3–4 captions and Results
    for trial identity, intervention, replication, field versus core location, and
    measured units. A second curator read the source design and comparison independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At an Ithaca apple orchard, annually mulched tree rows had cooler midday
  soil at 5 cm than monthly rototilled rows during summer 1989. In 1991 intact surface
  cores from mulched rows also retained more water at the same applied pressures.
source:
  git_revision: 49a1d7e86dcecb75043332261a07285361d85f7d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 8d023f7406e14d2080641b98575001db4d72b44550f4f2bfecfb141eb29d43f8
    role: target
  - path: reviews/structured/20261217T015501Z-cayuga-apple-orchard-groundcover/review.yaml
    sha256: 8a50501b905c64a00f85e17db20a341057b3e5768728bae46e8a9dfa8e609b1f
    role: context
targets:
- target_id: ENVO:00005772
  label: orchard soil
  path: data/habitats/terrestrial/orchard_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
scope:
  description: Two physical properties of the tree-row soil in a single experimental
    apple orchard in Ithaca, New York.
  selection: Apple trees grew in the sampled Hudson silty-clay loam and orchard floor
    treatments were assigned to tree-row strips. The field material meets the native
    orchard soil definition independently of the GOLD attestations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard_soil.yaml
  locator: Native identity and source attestation
  summary: Apple trees grew in the sampled Hudson silty-clay loam and orchard floor
    treatments were assigned to tree-row strips. The field material meets the native
    orchard soil definition independently of the GOLD attestations.
  snapshot_sha256: 8d023f7406e14d2080641b98575001db4d72b44550f4f2bfecfb141eb29d43f8
  accessed_at: '2026-12-17T05:24:56.200848Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.21273/JASHS.119.2.216
  locator: pp. 216–217, experimental design and tree-row groundcover methods
  summary: In a nonirrigated apple orchard at Ithaca, New York, Merwin et al. randomly
    assigned groundcover systems to tree-row strips in a blocked experiment split
    by cultivar. Six strips per treatment each contained eight trees. The hay-straw
    mulch was renewed annually, while the comparison strips were rototilled monthly
    during the growing season.
  snapshot_sha256: 3f87eb26b251acaa0ee01652306551c676cf13c2835c3504bf75350f05064237
  accessed_at: '2026-12-17T05:24:56.200848Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.21273/JASHS.119.2.216
  locator: Soil temperature Results and Fig. 4, 1989 midday field measurements
  summary: In summer 1989 the hay-straw mulch strips had cooler soil at 5 cm than
    the rototilled strips. In their midsummer summary the authors group mulch with
    crownvetch at 16–20 °C and rototillage with bare herbicide treatments at 25–28
    °C. Figure 4 reports six replicate readings per treatment and date, taken around
    midday at unshaded points. Overcast dates showed smaller treatment differences.
  snapshot_sha256: 3f87eb26b251acaa0ee01652306551c676cf13c2835c3504bf75350f05064237
  accessed_at: '2026-12-17T05:24:56.200848Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.21273/JASHS.119.2.216
  locator: Physical methods, Fig. 3 and soil-water-retention Results, intact topsoil
    cores
  summary: After six seasons, intact cores taken in August 1991 from 1–9 cm in the
    mulched strips retained more water per unit soil volume than cores from the rototilled
    strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per
    cubic centimetre of soil and six observations per treatment at each pressure.
    The authors found no significant treatment difference in the 1989 moisture-release
    test.
  snapshot_sha256: 3f87eb26b251acaa0ee01652306551c676cf13c2835c3504bf75350f05064237
  accessed_at: '2026-12-17T05:24:56.200848Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ithaca-orchard-soil-groundcover-physics/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ithaca-orchard-soil-groundcover-physics/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ithaca-orchard-soil-groundcover-physics/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Orchard floor management and soil temperature and moisture release
  outcome: supported
  summary: In a nonirrigated apple orchard at Ithaca, New York, Merwin et al. randomly
    assigned groundcover systems to tree-row strips in a blocked experiment split
    by cultivar. Six strips per treatment each contained eight trees. The hay-straw
    mulch was renewed annually, while the comparison strips were rototilled monthly
    during the growing season. In summer 1989 the hay-straw mulch strips had cooler
    soil at 5 cm than the rototilled strips. In their midsummer summary the authors
    group mulch with crownvetch at 16–20 °C and rototillage with bare herbicide treatments
    at 25–28 °C. Figure 4 reports six replicate readings per treatment and date, taken
    around midday at unshaded points. Overcast dates showed smaller treatment differences.
    After six seasons, intact cores taken in August 1991 from 1–9 cm in the mulched
    strips retained more water per unit soil volume than cores from the rototilled
    strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per
    cubic centimetre of soil and six observations per treatment at each pressure.
    The authors found no significant treatment difference in the 1989 moisture-release
    test.
  target_ids:
  - ENVO:00005772
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: ithaca-orchard-soil-groundcover-physics
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A separate Ithaca trial shows physical effects of groundcover on orchard
    soil
  description: In a nonirrigated apple orchard at Ithaca, New York, Merwin et al.
    randomly assigned groundcover systems to tree-row strips in a blocked experiment
    split by cultivar. Six strips per treatment each contained eight trees. The hay-straw
    mulch was renewed annually, while the comparison strips were rototilled monthly
    during the growing season. In summer 1989 the hay-straw mulch strips had cooler
    soil at 5 cm than the rototilled strips. In their midsummer summary the authors
    group mulch with crownvetch at 16–20 °C and rototillage with bare herbicide treatments
    at 25–28 °C. Figure 4 reports six replicate readings per treatment and date, taken
    around midday at unshaded points. Overcast dates showed smaller treatment differences.
    After six seasons, intact cores taken in August 1991 from 1–9 cm in the mulched
    strips retained more water per unit soil volume than cores from the rototilled
    strips at applied pressures of 2.8–40 kPa. Figure 3 reports grams of water per
    cubic centimetre of soil and six observations per treatment at each pressure.
    The authors found no significant treatment difference in the 1989 moisture-release
    test.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the replicated Ithaca comparison of field midday soil temperature
    and laboratory water retention of intact cores under hay-straw mulch and rototillage.
  finding_ids:
  - F1
  acceptance_checks:
  - Check native orchard soil identity, both GOLD source attestations and all three
    previous graphs.
  - Verify the strip-level randomized experiment and distinguish the grouped midsummer
    temperature ranges from measurements on field cores at applied pressures.
  - Regenerate one owner and validate the full native record, graph, history and evidence.
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
limitations:
- The field experiment was conducted on Hudson silty-clay loam at one orchard. In
  April 1986 the investigators planted alternating apple cultivar rows after eight
  years of hay production. The six field strips per treatment were the units of assignment.
  The eight trees in a strip, observation dates and successive pressures on a core
  do not add independent field replicates.
- Figure 4 describes roughly weekly midday measurements during the 1989 growing season.
  Methods specify May–September and the Results describe May–October. The reported
  midsummer temperature ranges group several treatments by thermal response. They
  do not give separate exact mulch or tillage means, night temperatures, continuous
  maxima or year-to-year differences.
- Figure 3 concerns extracted surface cores at imposed pressures. Figure 4 concerns
  temperatures measured in place. No rainfall event, soil-water flux, evapotranspiration,
  or nitrate loss is quantified by either comparison. The authors give LSD bars for
  treatment means at each pressure or date without reporting a pooled pair-specific
  confidence interval.
- The experiment compares an annually mulched orchard floor and a repeatedly cultivated
  orchard floor. Cover, disturbance, and vegetation could all differ. Their individual
  contributions to temperature and water retention were not experimentally separated.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T015501Z-cayuga-apple-orchard-groundcover
  relationship: The earlier Cayuga study measured chemical effects of another groundcover
    trial planted in 1992. The older graphs cover an acidic orchard soil incubation
    and winter flooding of a California almond orchard. This 1986 Ithaca trial measures
    a thermal response in place and water retention of harvested surface cores.
```
