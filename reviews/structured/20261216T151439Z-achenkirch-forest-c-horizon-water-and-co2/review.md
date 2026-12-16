# Soil-air carbon dioxide across four field visits and water content after watering forest C-horizon profiles at Achenkirch

- Review: 20261216T151439Z-achenkirch-forest-c-horizon-water-and-co2
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:12:36.243253Z
- Finished UTC: 2026-12-16T15:14:39.586384Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Achenkirch, CO₂ concentration in C-horizon soil air was highest on the July visit and lowest on the February visit. In a separate 166-day laboratory comparison, watered whole-profile columns had higher mean C-horizon water content at harvest than columns allowed to dry.

## Scope And Provenance

Seasonal pore-gas measurements at three C-horizon sampling points and a separate endpoint comparison of C-horizon soil in paired whole-profile columns from Achenkirch, Austria.

Selection: GOLD 6012 records the C horizon in a temperate forest soil profile. At Achenkirch the authors identify a C horizon of fine-grained angular dolomite gravel, lying between their mixed A/C horizon and solid bedrock. The field pits and recovered soil columns provide separate observations directly from this named C horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a84290851a | data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml | generated | temperate forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a84290851a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a84290851a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a84290851a | The native validation passed. |

## Scientific And Domain Assessments

### Field soil air and water retention in recovered forest C horizons at Achenkirch

evidence: supported. Targets: habitatmech:GOLD.a84290851a.

At Achenkirch in the Austrian Northern Limestone Alps, three pits at one spruce-dominated temperate forest were instrumented and backfilled by soil horizon. Field soil air was sampled in the C horizon at a reported depth of 38 ± 4 cm, on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit represented a single date in that season. C-horizon soil-air CO₂ measured with an infrared gas analyzer was 3,909 ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143 ± 576 ppm on the May, July, October and February visits, respectively. Table 3 reports means ± SE for the three pits. These are concentrations in soil air. On the same four dates the carbon isotope composition (δ¹³C) of CO₂ sampled from the C-horizon soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and −20.59 ± 0.84‰, respectively (Table 3, mean ± SE across three soil pits). The values describe collected gas samples. At five randomly distributed locations at the Achenkirch site in November 2011, the researchers collected paired whole-profile cores including the C horizon. The deepest portion of the C horizon was added from below where stones stopped insertion of the corer. Five whole-profile columns received water to maintain near-field capacity and five were allowed to dry. These dolomite cores were incubated for 166 days. After the columns were disassembled, gravimetric water content in sieved C-horizon soil averaged 21.5 ± 3.6 mass% in the watered whole-profile columns and 15.0 ± 3.0 mass% in columns allowed to dry (Table 1, mean ± SE, five columns per group). These endpoint means describe the sampled material. The authors supply no C-horizon-specific significance test.

## Findings

### F1: Achenkirch supplies direct field soil-air measurements and a distinct watering comparison for the temperate forest C horizon

minor / open / confirmed; issue key: achenkirch-forest-c-horizon-water-and-co2.

At Achenkirch in the Austrian Northern Limestone Alps, three pits at one spruce-dominated temperate forest were instrumented and backfilled by soil horizon. Field soil air was sampled in the C horizon at a reported depth of 38 ± 4 cm, on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit represented a single date in that season. C-horizon soil-air CO₂ measured with an infrared gas analyzer was 3,909 ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143 ± 576 ppm on the May, July, October and February visits, respectively. Table 3 reports means ± SE for the three pits. These are concentrations in soil air. On the same four dates the carbon isotope composition (δ¹³C) of CO₂ sampled from the C-horizon soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and −20.59 ± 0.84‰, respectively (Table 3, mean ± SE across three soil pits). The values describe collected gas samples. At five randomly distributed locations at the Achenkirch site in November 2011, the researchers collected paired whole-profile cores including the C horizon. The deepest portion of the C horizon was added from below where stones stopped insertion of the corer. Five whole-profile columns received water to maintain near-field capacity and five were allowed to dry. These dolomite cores were incubated for 166 days. After the columns were disassembled, gravimetric water content in sieved C-horizon soil averaged 21.5 ± 3.6 mass% in the watered whole-profile columns and 15.0 ± 3.0 mass% in columns allowed to dry (Table 1, mean ± SE, five columns per group). These endpoint means describe the sampled material. The authors supply no C-horizon-specific significance test.

## Recommended Actions And Acceptance Checks

### ACT1

Append the four field soil-air observations and the separate laboratory wet/dry moisture comparison at Achenkirch.

- Read C-horizon identities in the field and column Methods and preserve the distinction from the A/C transition and bedrock.
- Verify all dated C-horizon concentrations and isotope means against Table 3 with the spatial sample unit and SE.
- Verify the five-pair 166-day water manipulation, the endpoint measured in C-horizon material and the absence of a stated C-horizon pairwise significance result.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml; Native identity and source attestation | supports | GOLD 6012 records the C horizon in a temperate forest soil profile. At Achenkirch the authors identify a C horizon of fine-grained angular dolomite gravel, lying between their mixed A/C horizon and solid bedrock. The field pits and recovered soil columns provide separate observations directly from this named C horizon. |
| E2 | https://doi.org/10.1007/s10533-015-0097-0; Methods, Site description and Field measurements, and footnote of Table 3. | supports | At Achenkirch in the Austrian Northern Limestone Alps, three pits at one spruce-dominated temperate forest were instrumented and backfilled by soil horizon. Field soil air was sampled in the C horizon at a reported depth of 38 ± 4 cm, on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit represented a single date in that season. |
| E3 | https://doi.org/10.1007/s10533-015-0097-0; Table 3, Achenkirch dolomite site, CO₂ concentration in soil, C row. | supports | C-horizon soil-air CO₂ measured with an infrared gas analyzer was 3,909 ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143 ± 576 ppm on the May, July, October and February visits, respectively. Table 3 reports means ± SE for the three pits. These are concentrations in soil air. |
| E4 | https://doi.org/10.1007/s10533-015-0097-0; Table 3, isotopic signature of soil CO₂, C row. | supports | On the same four dates the carbon isotope composition (δ¹³C) of CO₂ sampled from the C-horizon soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and −20.59 ± 0.84‰, respectively (Table 3, mean ± SE across three soil pits). The values describe collected gas samples. |
| E5 | https://doi.org/10.1007/s10533-015-0097-0; Methods, Soil column sampling and treatment; Incubation and sampling; and Soil and bedrock analysis. | supports | At five randomly distributed locations at the Achenkirch site in November 2011, the researchers collected paired whole-profile cores including the C horizon. The deepest portion of the C horizon was added from below where stones stopped insertion of the corer. Five whole-profile columns received water to maintain near-field capacity and five were allowed to dry. These dolomite cores were incubated for 166 days. |
| E6 | https://doi.org/10.1007/s10533-015-0097-0; Table 1, dolomite whole-profile wet and dry columns, post-incubation water content, C row. | supports | After the columns were disassembled, gravimetric water content in sieved C-horizon soil averaged 21.5 ± 3.6 mass% in the watered whole-profile columns and 15.0 ± 3.0 mass% in columns allowed to dry (Table 1, mean ± SE, five columns per group). These endpoint means describe the sampled material. The authors supply no C-horizon-specific significance test. |

## Limits And Additional Notes

- The four field dates came from three repeatedly sampled pits at a single forest. There was one sampling date per season and no manipulated seasonal driver. No pairwise significance for those four C-horizon concentrations or isotope values is supplied.
- Gas was sampled from the horizon after pit installation and backfilling. Soil-air concentrations and isotope composition differ from the separate estimates of whole-soil surface efflux. These field observations do not partition biological and carbonate-derived CO₂ sources or measure a horizon-specific field weathering rate.
- The recovered whole-profile columns included C-horizon gravel added from below. Field sampling and watering of the columns had separate designs. Within-pair randomized assignment to water regimes was not stated. C-horizon gravimetric moisture was measured after disassembly of the columns at the end of the 166-day experiment. The paper identifies significant wet/dry differences for the organic layer and A horizon only.
- The limestone site, separately incubated A-horizon cores, modeled source fractions, and dissolved-carbon leachate are separate measurements and do not contribute an endpoint in this graph.
- GOLD 6012 records the C horizon in a temperate forest soil profile. At Achenkirch the authors identify a C horizon of fine-grained angular dolomite gravel, lying between their mixed A/C horizon and solid bedrock. The field pits and recovered soil columns provide separate observations directly from this named C horizon.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T151439Z-achenkirch-forest-c-horizon-water-and-co2
kind: record
repository: CultureBotAI/HabitatMech
title: Soil-air carbon dioxide across four field visits and water content after watering
  forest C-horizon profiles at Achenkirch
started_at: '2026-12-16T15:12:36.243253Z'
finished_at: '2026-12-16T15:14:39.586384Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the source profile identity, the original Table 3 field
    series and the separate Table 1 moisture endpoint against their design and an
    independent scientific readback.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Achenkirch, CO₂ concentration in C-horizon soil air was highest on the
  July visit and lowest on the February visit. In a separate 166-day laboratory comparison,
  watered whole-profile columns had higher mean C-horizon water content at harvest
  than columns allowed to dry.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml
    sha256: da74d09b29b12b2b2bc83be5ef831a61af64c3367e9feb3d1d493e1049000fbd
    role: target
  - path: reviews/structured/20261211T033309Z-temperate-ec-horizons-assay-audit/review.yaml
    sha256: 127f405d6fe36233427ee93cdc684fc3e85293d3b8891b81bfc8c689c066450b
    role: context
  - path: reviews/structured/20261211T035452Z-temperate-ec-horizons-applied-assays/review.yaml
    sha256: 8d29c8321214e1016daaaeaf67320bc8ee2f5532cc5e169cc68d87c84b48fd7e
    role: context
targets:
- target_id: habitatmech:GOLD.a84290851a
  label: temperate forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__42a62f47.yaml
    role: Authoritative study graph
scope:
  description: Seasonal pore-gas measurements at three C-horizon sampling points and
    a separate endpoint comparison of C-horizon soil in paired whole-profile columns
    from Achenkirch, Austria.
  selection: GOLD 6012 records the C horizon in a temperate forest soil profile. At
    Achenkirch the authors identify a C horizon of fine-grained angular dolomite gravel,
    lying between their mixed A/C horizon and solid bedrock. The field pits and recovered
    soil columns provide separate observations directly from this named C horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a84290851a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml
  locator: Native identity and source attestation
  summary: GOLD 6012 records the C horizon in a temperate forest soil profile. At
    Achenkirch the authors identify a C horizon of fine-grained angular dolomite gravel,
    lying between their mixed A/C horizon and solid bedrock. The field pits and recovered
    soil columns provide separate observations directly from this named C horizon.
  snapshot_sha256: da74d09b29b12b2b2bc83be5ef831a61af64c3367e9feb3d1d493e1049000fbd
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-015-0097-0
  locator: Methods, Site description and Field measurements, and footnote of Table
    3.
  summary: At Achenkirch in the Austrian Northern Limestone Alps, three pits at one
    spruce-dominated temperate forest were instrumented and backfilled by soil horizon.
    Field soil air was sampled in the C horizon at a reported depth of 38 ± 4 cm,
    on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit represented
    a single date in that season.
  snapshot_sha256: 22b4c35fa848c99af2d005e1d1a9920563f3f46f48af5af8c4debe755360b1fa
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-015-0097-0
  locator: Table 3, Achenkirch dolomite site, CO₂ concentration in soil, C row.
  summary: C-horizon soil-air CO₂ measured with an infrared gas analyzer was 3,909
    ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143 ± 576 ppm on the May, July, October
    and February visits, respectively. Table 3 reports means ± SE for the three pits.
    These are concentrations in soil air.
  snapshot_sha256: adeec6a8035937321acd85d523cf51e404d12afaedb77bab8a81eaab2b63e0cb
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-015-0097-0
  locator: Table 3, isotopic signature of soil CO₂, C row.
  summary: On the same four dates the carbon isotope composition (δ¹³C) of CO₂ sampled
    from the C-horizon soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and
    −20.59 ± 0.84‰, respectively (Table 3, mean ± SE across three soil pits). The
    values describe collected gas samples.
  snapshot_sha256: adeec6a8035937321acd85d523cf51e404d12afaedb77bab8a81eaab2b63e0cb
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-015-0097-0
  locator: Methods, Soil column sampling and treatment; Incubation and sampling; and
    Soil and bedrock analysis.
  summary: At five randomly distributed locations at the Achenkirch site in November
    2011, the researchers collected paired whole-profile cores including the C horizon.
    The deepest portion of the C horizon was added from below where stones stopped
    insertion of the corer. Five whole-profile columns received water to maintain
    near-field capacity and five were allowed to dry. These dolomite cores were incubated
    for 166 days.
  snapshot_sha256: 22b4c35fa848c99af2d005e1d1a9920563f3f46f48af5af8c4debe755360b1fa
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-015-0097-0
  locator: Table 1, dolomite whole-profile wet and dry columns, post-incubation water
    content, C row.
  summary: After the columns were disassembled, gravimetric water content in sieved
    C-horizon soil averaged 21.5 ± 3.6 mass% in the watered whole-profile columns
    and 15.0 ± 3.0 mass% in columns allowed to dry (Table 1, mean ± SE, five columns
    per group). These endpoint means describe the sampled material. The authors supply
    no C-horizon-specific significance test.
  snapshot_sha256: 0457313a68a31427856d0359f4aef9097bc754b5331df61f77e4073389386ef5
  accessed_at: '2026-12-16T15:14:39.586384Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__42a62f47.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a84290851a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/achenkirch-forest-c-horizon-water-and-co2/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a84290851a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/achenkirch-forest-c-horizon-water-and-co2/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/achenkirch-forest-c-horizon-water-and-co2/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a84290851a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field soil air and water retention in recovered forest C horizons at Achenkirch
  outcome: supported
  summary: At Achenkirch in the Austrian Northern Limestone Alps, three pits at one
    spruce-dominated temperate forest were instrumented and backfilled by soil horizon.
    Field soil air was sampled in the C horizon at a reported depth of 38 ± 4 cm,
    on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit represented
    a single date in that season. C-horizon soil-air CO₂ measured with an infrared
    gas analyzer was 3,909 ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143 ± 576 ppm on
    the May, July, October and February visits, respectively. Table 3 reports means
    ± SE for the three pits. These are concentrations in soil air. On the same four
    dates the carbon isotope composition (δ¹³C) of CO₂ sampled from the C-horizon
    soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and −20.59 ± 0.84‰, respectively
    (Table 3, mean ± SE across three soil pits). The values describe collected gas
    samples. At five randomly distributed locations at the Achenkirch site in November
    2011, the researchers collected paired whole-profile cores including the C horizon.
    The deepest portion of the C horizon was added from below where stones stopped
    insertion of the corer. Five whole-profile columns received water to maintain
    near-field capacity and five were allowed to dry. These dolomite cores were incubated
    for 166 days. After the columns were disassembled, gravimetric water content in
    sieved C-horizon soil averaged 21.5 ± 3.6 mass% in the watered whole-profile columns
    and 15.0 ± 3.0 mass% in columns allowed to dry (Table 1, mean ± SE, five columns
    per group). These endpoint means describe the sampled material. The authors supply
    no C-horizon-specific significance test.
  target_ids:
  - habitatmech:GOLD.a84290851a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: achenkirch-forest-c-horizon-water-and-co2
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Achenkirch supplies direct field soil-air measurements and a distinct watering
    comparison for the temperate forest C horizon
  description: At Achenkirch in the Austrian Northern Limestone Alps, three pits at
    one spruce-dominated temperate forest were instrumented and backfilled by soil
    horizon. Field soil air was sampled in the C horizon at a reported depth of 38
    ± 4 cm, on 16 May, 9 July and 8 October 2012 and 26 February 2013. Each visit
    represented a single date in that season. C-horizon soil-air CO₂ measured with
    an infrared gas analyzer was 3,909 ± 581, 8,800 ± 1,439, 7,055 ± 778 and 2,143
    ± 576 ppm on the May, July, October and February visits, respectively. Table 3
    reports means ± SE for the three pits. These are concentrations in soil air. On
    the same four dates the carbon isotope composition (δ¹³C) of CO₂ sampled from
    the C-horizon soil air was −19.30 ± 0.37, −23.72 ± 0.31, −23.16 ± 0.29 and −20.59
    ± 0.84‰, respectively (Table 3, mean ± SE across three soil pits). The values
    describe collected gas samples. At five randomly distributed locations at the
    Achenkirch site in November 2011, the researchers collected paired whole-profile
    cores including the C horizon. The deepest portion of the C horizon was added
    from below where stones stopped insertion of the corer. Five whole-profile columns
    received water to maintain near-field capacity and five were allowed to dry. These
    dolomite cores were incubated for 166 days. After the columns were disassembled,
    gravimetric water content in sieved C-horizon soil averaged 21.5 ± 3.6 mass% in
    the watered whole-profile columns and 15.0 ± 3.0 mass% in columns allowed to dry
    (Table 1, mean ± SE, five columns per group). These endpoint means describe the
    sampled material. The authors supply no C-horizon-specific significance test.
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
  - habitatmech:GOLD.a84290851a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__42a62f47.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the four field soil-air observations and the separate laboratory
    wet/dry moisture comparison at Achenkirch.
  finding_ids:
  - F1
  acceptance_checks:
  - Read C-horizon identities in the field and column Methods and preserve the distinction
    from the A/C transition and bedrock.
  - Verify all dated C-horizon concentrations and isotope means against Table 3 with
    the spatial sample unit and SE.
  - Verify the five-pair 166-day water manipulation, the endpoint measured in C-horizon
    material and the absence of a stated C-horizon pairwise significance result.
  target_ids:
  - habitatmech:GOLD.a84290851a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__42a62f47.yaml
    role: Authoritative study graph
limitations:
- The four field dates came from three repeatedly sampled pits at a single forest.
  There was one sampling date per season and no manipulated seasonal driver. No pairwise
  significance for those four C-horizon concentrations or isotope values is supplied.
- Gas was sampled from the horizon after pit installation and backfilling. Soil-air
  concentrations and isotope composition differ from the separate estimates of whole-soil
  surface efflux. These field observations do not partition biological and carbonate-derived
  CO₂ sources or measure a horizon-specific field weathering rate.
- The recovered whole-profile columns included C-horizon gravel added from below.
  Field sampling and watering of the columns had separate designs. Within-pair randomized
  assignment to water regimes was not stated. C-horizon gravimetric moisture was measured
  after disassembly of the columns at the end of the 166-day experiment. The paper
  identifies significant wet/dry differences for the organic layer and A horizon only.
- The limestone site, separately incubated A-horizon cores, modeled source fractions,
  and dissolved-carbon leachate are separate measurements and do not contribute an
  endpoint in this graph.
- GOLD 6012 records the C horizon in a temperate forest soil profile. At Achenkirch
  the authors identify a C horizon of fine-grained angular dolomite gravel, lying
  between their mixed A/C horizon and solid bedrock. The field pits and recovered
  soil columns provide separate observations directly from this named C horizon.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T035452Z-temperate-ec-horizons-applied-assays
  relationship: The earlier review closed F1 (parent context), F2 (citation repair),
    and F3 (definition restriction). Its Pastore et al. C-horizon extract experiment
    in the German Mangfallgebirge used dolomite and reported calcium release and organic
    acid recovery. The independent Austrian field gas observations and laboratory
    water comparison preserve the assessment and measured endpoints of that graph.
```
