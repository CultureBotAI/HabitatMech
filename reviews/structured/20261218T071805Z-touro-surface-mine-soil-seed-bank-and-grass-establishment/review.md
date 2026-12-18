# Seedling emergence and plant growth in bare and amended Touro copper mine soils

- Review: 20261218T071805Z-touro-surface-mine-soil-seed-bank-and-grass-establishment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:15:42.485150Z
- Finished UTC: 2026-12-18T07:18:05.712921Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bare mine samples yielded few seedlings in emergence trays. In a separate pot experiment, adding garden soil increased mixed-species aboveground biomass. Liming raised pH and the mean biomass stayed below 0.5 g per pot.

## Scope And Provenance

Seedling emergence from surface mine soils and growth in pots of amended waste-heap soil.

Selection: The authors sampled soil from the open pit. The record identifies surface mine soil. Off-mine and garden reference materials are study comparators.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5d7d7a383575e8b71dfdbb6ac9815b70c3347669.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |

## Scientific And Domain Assessments

### Soil cover history, seedling emergence and amendment responses at Touro

evidence: supported. Targets: habitatmech:GOLD.6dcf5c1705.

At the Touro open-pit copper mine, investigators collected the upper 20 cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km outside the mine supplied reference soil. Four samples per soil type supplied the emergence trays. The bare mine soils had pH 4.0 and 4.31% organic matter. The six cover-soil composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic matter. The covers differed in materials and establishment history. During 115 days in 800 cm³ trays, bare slope soil averaged at most 6.25 emerged plants, on day 94. Bare heap-top soil averaged 0.25 plants on days 73 and 80, the only days with plants. The Tec-2 cover soil reached about 100 individuals per tray and the off-mine reference about 70. These standing counts peaked at different times. For the greenhouse experiment the authors pooled soil from six locations on top of the waste heap. They compared unamended soil, limed soil, an equal-volume mixture of mine and garden soil, and garden soil alone. Each treatment had ten pots in each sowing design. Suspension pH was 3.70 for unamended mine soil, 6.5 with calcium carbonate, 7.07 for the mine–garden mixture and 7.74 for garden soil. The addition of garden soil also changed nutrient content and texture. At 12 weeks no individually sown plants survived in unamended mine soil, although perennial ryegrass germinated and grew there for several weeks. In four-species pots, perennial ryegrass was the only species surviving to harvest on unamended soil. After 12 weeks the combined aboveground biomass of plants in four-species pots was about 3 g per pot in garden soil and in the mine–garden mixture. It was below 0.5 g per pot in both unamended and limed mine soil. The authors report P &lt; 0.001 for the contrast.

## Findings

### F1: The surface mine soil record lacks a comparison of seedling emergence and establishment across amendments

minor / open / confirmed; issue key: touro-surface-mine-soil-seed-bank-and-grass-establishment.

At the Touro open-pit copper mine, investigators collected the upper 20 cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km outside the mine supplied reference soil. Four samples per soil type supplied the emergence trays. The bare mine soils had pH 4.0 and 4.31% organic matter. The six cover-soil composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic matter. The covers differed in materials and establishment history. During 115 days in 800 cm³ trays, bare slope soil averaged at most 6.25 emerged plants, on day 94. Bare heap-top soil averaged 0.25 plants on days 73 and 80, the only days with plants. The Tec-2 cover soil reached about 100 individuals per tray and the off-mine reference about 70. These standing counts peaked at different times. For the greenhouse experiment the authors pooled soil from six locations on top of the waste heap. They compared unamended soil, limed soil, an equal-volume mixture of mine and garden soil, and garden soil alone. Each treatment had ten pots in each sowing design. Suspension pH was 3.70 for unamended mine soil, 6.5 with calcium carbonate, 7.07 for the mine–garden mixture and 7.74 for garden soil. The addition of garden soil also changed nutrient content and texture. At 12 weeks no individually sown plants survived in unamended mine soil, although perennial ryegrass germinated and grew there for several weeks. In four-species pots, perennial ryegrass was the only species surviving to harvest on unamended soil. After 12 weeks the combined aboveground biomass of plants in four-species pots was about 3 g per pot in garden soil and in the mine–garden mixture. It was below 0.5 g per pot in both unamended and limed mine soil. The authors report P &lt; 0.001 for the contrast.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field soil properties, emergence trays and controlled pot experiments with their distinct sampling units.

- Match Table 1 soil composites to their field sites.
- Separate the 115-day emergence trays from the 12-week pot trials.
- Check survival by sowing design and harvest fraction against the results and Figure 6.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; Native identity and source attestation | supports | The authors sampled soil from the open pit. The record identifies surface mine soil. Off-mine and garden reference materials are study comparators. |
| E2 | https://doi.org/10.5194/we-13-69-2013; Section 2.1 and Table 1, field sampling and tray replicates | supports | At the Touro open-pit copper mine, investigators collected the upper 20 cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km outside the mine supplied reference soil. Four samples per soil type supplied the emergence trays. |
| E3 | https://doi.org/10.5194/we-13-69-2013; Table 1, soil composites | supports | The bare mine soils had pH 4.0 and 4.31% organic matter. The six cover-soil composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic matter. The covers differed in materials and establishment history. |
| E4 | https://doi.org/10.5194/we-13-69-2013; Section 3.1 and Figures 1–2, standing counts | supports | During 115 days in 800 cm³ trays, bare slope soil averaged at most 6.25 emerged plants, on day 94. Bare heap-top soil averaged 0.25 plants on days 73 and 80, the only days with plants. The Tec-2 cover soil reached about 100 individuals per tray and the off-mine reference about 70. These standing counts peaked at different times. |
| E5 | https://doi.org/10.5194/we-13-69-2013; Section 2.2, pooling and pot designs | supports | For the greenhouse experiment the authors pooled soil from six locations on top of the waste heap. They compared unamended soil, limed soil, an equal-volume mixture of mine and garden soil, and garden soil alone. Each treatment had ten pots in each sowing design. |
| E6 | https://doi.org/10.5194/we-13-69-2013; Section 2.2, suspension pH | supports | Suspension pH was 3.70 for unamended mine soil, 6.5 with calcium carbonate, 7.07 for the mine–garden mixture and 7.74 for garden soil. The addition of garden soil also changed nutrient content and texture. |
| E7 | https://doi.org/10.5194/we-13-69-2013; Sections 3.2.1–2, survival in separate sowing designs | supports | At 12 weeks no individually sown plants survived in unamended mine soil, although perennial ryegrass germinated and grew there for several weeks. In four-species pots, perennial ryegrass was the only species surviving to harvest on unamended soil. |
| E8 | https://doi.org/10.5194/we-13-69-2013; Section 3.2.2 and Figure 6, aboveground biomass | supports | After 12 weeks the combined aboveground biomass of plants in four-species pots was about 3 g per pot in garden soil and in the mine–garden mixture. It was below 0.5 g per pot in both unamended and limed mine soil. The authors report P &lt; 0.001 for the contrast. |

## Limits And Additional Notes

- Cover soils differed in exposure and vegetation history. Tray counts describe emergence under the test conditions.
- The pot experiment used pooled waste-heap soil. Adding garden soil changed several properties together.
- Pot volume and plant density differed between the two sowing designs. The mixture harvest covered aboveground tissue only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T071805Z-touro-surface-mine-soil-seed-bank-and-grass-establishment
kind: record
repository: CultureBotAI/HabitatMech
title: Seedling emergence and plant growth in bare and amended Touro copper mine soils
started_at: '2026-12-18T07:15:42.485150Z'
finished_at: '2026-12-18T07:18:05.712921Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked site identities and soil chemistry against Table 1,
    read the emergence counts, and verified survival and the harvested fraction under
    each sowing design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bare mine samples yielded few seedlings in emergence trays. In a separate
  pot experiment, adding garden soil increased mixed-species aboveground biomass.
  Liming raised pH and the mean biomass stayed below 0.5 g per pot.
source:
  git_revision: 5d7d7a383575e8b71dfdbb6ac9815b70c3347669
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: 79fabf77f8250fe19fbbd2937f2082a2f660e739178a5890322c9caec437bc08
    role: target
  - path: reviews/structured/20261217T112607Z-qilian-mine-soil-biomass-and-bacterial-richness-measurements/review.yaml
    sha256: 656a432cb8367ebf75c63c36a920b26a87b059c0bb394bdc37d2f4c8a784e5e8
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  label: surface mine soil
  path: data/habitats/terrestrial/surface_mine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
scope:
  description: Seedling emergence from surface mine soils and growth in pots of amended
    waste-heap soil.
  selection: The authors sampled soil from the open pit. The record identifies surface
    mine soil. Off-mine and garden reference materials are study comparators.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: Native identity and source attestation
  summary: The authors sampled soil from the open pit. The record identifies surface
    mine soil. Off-mine and garden reference materials are study comparators.
  snapshot_sha256: 79fabf77f8250fe19fbbd2937f2082a2f660e739178a5890322c9caec437bc08
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Section 2.1 and Table 1, field sampling and tray replicates
  summary: At the Touro open-pit copper mine, investigators collected the upper 20
    cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km outside
    the mine supplied reference soil. Four samples per soil type supplied the emergence
    trays.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Table 1, soil composites
  summary: The bare mine soils had pH 4.0 and 4.31% organic matter. The six cover-soil
    composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic matter. The covers
    differed in materials and establishment history.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Section 3.1 and Figures 1–2, standing counts
  summary: During 115 days in 800 cm³ trays, bare slope soil averaged at most 6.25
    emerged plants, on day 94. Bare heap-top soil averaged 0.25 plants on days 73
    and 80, the only days with plants. The Tec-2 cover soil reached about 100 individuals
    per tray and the off-mine reference about 70. These standing counts peaked at
    different times.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Section 2.2, pooling and pot designs
  summary: For the greenhouse experiment the authors pooled soil from six locations
    on top of the waste heap. They compared unamended soil, limed soil, an equal-volume
    mixture of mine and garden soil, and garden soil alone. Each treatment had ten
    pots in each sowing design.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Section 2.2, suspension pH
  summary: Suspension pH was 3.70 for unamended mine soil, 6.5 with calcium carbonate,
    7.07 for the mine–garden mixture and 7.74 for garden soil. The addition of garden
    soil also changed nutrient content and texture.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Sections 3.2.1–2, survival in separate sowing designs
  summary: At 12 weeks no individually sown plants survived in unamended mine soil,
    although perennial ryegrass germinated and grew there for several weeks. In four-species
    pots, perennial ryegrass was the only species surviving to harvest on unamended
    soil.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.5194/we-13-69-2013
  locator: Section 3.2.2 and Figure 6, aboveground biomass
  summary: After 12 weeks the combined aboveground biomass of plants in four-species
    pots was about 3 g per pot in garden soil and in the mine–garden mixture. It was
    below 0.5 g per pot in both unamended and limed mine soil. The authors report
    P < 0.001 for the contrast.
  snapshot_sha256: 20653c252702aa1eff83cd6bc815166fda8b366a534f292ec478aee22bddb300
  accessed_at: '2026-12-18T07:18:05.712921Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/touro-surface-mine-soil-seed-bank-and-grass-establishment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/touro-surface-mine-soil-seed-bank-and-grass-establishment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/touro-surface-mine-soil-seed-bank-and-grass-establishment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil cover history, seedling emergence and amendment responses at Touro
  outcome: supported
  summary: At the Touro open-pit copper mine, investigators collected the upper 20
    cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km outside
    the mine supplied reference soil. Four samples per soil type supplied the emergence
    trays. The bare mine soils had pH 4.0 and 4.31% organic matter. The six cover-soil
    composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic matter. The covers
    differed in materials and establishment history. During 115 days in 800 cm³ trays,
    bare slope soil averaged at most 6.25 emerged plants, on day 94. Bare heap-top
    soil averaged 0.25 plants on days 73 and 80, the only days with plants. The Tec-2
    cover soil reached about 100 individuals per tray and the off-mine reference about
    70. These standing counts peaked at different times. For the greenhouse experiment
    the authors pooled soil from six locations on top of the waste heap. They compared
    unamended soil, limed soil, an equal-volume mixture of mine and garden soil, and
    garden soil alone. Each treatment had ten pots in each sowing design. Suspension
    pH was 3.70 for unamended mine soil, 6.5 with calcium carbonate, 7.07 for the
    mine–garden mixture and 7.74 for garden soil. The addition of garden soil also
    changed nutrient content and texture. At 12 weeks no individually sown plants
    survived in unamended mine soil, although perennial ryegrass germinated and grew
    there for several weeks. In four-species pots, perennial ryegrass was the only
    species surviving to harvest on unamended soil. After 12 weeks the combined aboveground
    biomass of plants in four-species pots was about 3 g per pot in garden soil and
    in the mine–garden mixture. It was below 0.5 g per pot in both unamended and limed
    mine soil. The authors report P < 0.001 for the contrast.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: touro-surface-mine-soil-seed-bank-and-grass-establishment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The surface mine soil record lacks a comparison of seedling emergence and
    establishment across amendments
  description: At the Touro open-pit copper mine, investigators collected the upper
    20 cm of bare waste-heap soil and six soil covers. A eucalypt plantation 2 km
    outside the mine supplied reference soil. Four samples per soil type supplied
    the emergence trays. The bare mine soils had pH 4.0 and 4.31% organic matter.
    The six cover-soil composites ranged from pH 7.5 to 8.1 and 7.44% to 16.38% organic
    matter. The covers differed in materials and establishment history. During 115
    days in 800 cm³ trays, bare slope soil averaged at most 6.25 emerged plants, on
    day 94. Bare heap-top soil averaged 0.25 plants on days 73 and 80, the only days
    with plants. The Tec-2 cover soil reached about 100 individuals per tray and the
    off-mine reference about 70. These standing counts peaked at different times.
    For the greenhouse experiment the authors pooled soil from six locations on top
    of the waste heap. They compared unamended soil, limed soil, an equal-volume mixture
    of mine and garden soil, and garden soil alone. Each treatment had ten pots in
    each sowing design. Suspension pH was 3.70 for unamended mine soil, 6.5 with calcium
    carbonate, 7.07 for the mine–garden mixture and 7.74 for garden soil. The addition
    of garden soil also changed nutrient content and texture. At 12 weeks no individually
    sown plants survived in unamended mine soil, although perennial ryegrass germinated
    and grew there for several weeks. In four-species pots, perennial ryegrass was
    the only species surviving to harvest on unamended soil. After 12 weeks the combined
    aboveground biomass of plants in four-species pots was about 3 g per pot in garden
    soil and in the mine–garden mixture. It was below 0.5 g per pot in both unamended
    and limed mine soil. The authors report P < 0.001 for the contrast.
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
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field soil properties, emergence trays and controlled pot experiments
    with their distinct sampling units.
  finding_ids:
  - F1
  acceptance_checks:
  - Match Table 1 soil composites to their field sites.
  - Separate the 115-day emergence trays from the 12-week pot trials.
  - Check survival by sowing design and harvest fraction against the results and Figure
    6.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
limitations:
- Cover soils differed in exposure and vegetation history. Tray counts describe emergence
  under the test conditions.
- The pot experiment used pooled waste-heap soil. Adding garden soil changed several
  properties together.
- Pot volume and plant density differed between the two sowing designs. The mixture
  harvest covered aboveground tissue only.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T112607Z-qilian-mine-soil-biomass-and-bacterial-richness-measurements
  relationship: The Qilian review addresses carbon and community measurements in an
    earlier graph on the same habitat.
```
